#!/usr/bin/perl -w
# Copyright 2026 Venu Anand A. Licence: AGPL-3.0, like the Open Food Facts code it uses.
# Runs Open Food Facts' ingredients reader on real ingredient lists and records, for every product,
# how many ingredients it finds and which ones it does not recognise, plus the detected additives.
# Usage: read_labels.pl <input.json> <name>. Input: a list of [code, lang, ingredients_text].
use ProductOpener::PerlStandards;
use utf8;
use JSON;
use ProductOpener::Config qw/:all/;
use ProductOpener::Ingredients qw/extract_ingredients_from_text extract_additives_from_text/;

my ($input, $name) = @ARGV;
my $json = JSON->new->utf8->canonical;
my $rows;
{
	local $/;
	open(my $in, '<', $input) or die "cannot read $input: $!";
	$rows = $json->decode(<$in>);
	close($in);
}
my %products;
my ($ingredients_n, $unknown_n) = (0, 0);

sub walk ($ingredients_ref, $depth, $list_ref) {
	foreach my $ingredient_ref (@$ingredients_ref) {
		$ingredients_n++;
		my $known = $ingredient_ref->{is_in_taxonomy} ? 1 : 0;
		$unknown_n++ if not $known;
		push @$list_ref, [$depth, $ingredient_ref->{text}, $ingredient_ref->{id}, $known];
		walk($ingredient_ref->{ingredients}, $depth + 1, $list_ref) if $ingredient_ref->{ingredients};
	}
	return;
}
foreach my $row (@$rows) {
	my ($code, $lang, $text) = @$row;
	my $product_ref = {lc => "en", ingredients_text => $text};
	extract_ingredients_from_text($product_ref);
	extract_additives_from_text($product_ref);
	my @list;
	walk($product_ref->{ingredients} // [], 0, \@list);
	$products{$code} = {ingredients => \@list, additives => $product_ref->{additives_tags} // []};
}
print "$name products: " . scalar(@$rows) . "  ingredients: $ingredients_n  unknown: $unknown_n\n";
open(my $out, '>', "/data/$name.ids.json") or die "cannot write: $!";
print $out $json->encode({products => \%products, ingredients_n => $ingredients_n, unknown_n => $unknown_n});
close($out);
