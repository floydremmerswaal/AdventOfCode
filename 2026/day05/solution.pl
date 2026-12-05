#!/usr/bin/env perl
use strict;
use warnings;
use feature 'say';

# [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
# [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
# [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
# [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
# [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

my %OPERATIES = (
    append => sub { my ($x, $n) = @_; 
    if ($x == 0 ){
        return $n;
    }
    $x . $n },
    divide => sub { my ($x, $n) = @_; int($x / $n)},
    times => sub { my ($x, $n) = @_; $x * $n },

    substitute => sub { my ($x, $van, $naar) = @_; 
    my $s = $x;
    $s =~ s/$van/$naar/g;
    int($s) ;
    },

    backspace => sub { my ($x) = @_; int($x / 10)},
    octal => sub { my ($x) = @_; 
    my $s = sprintf("%o", $x);
    int($s);
    },

);

sub lees_bestand {
    my ($naam) = @_;
    open my $fh, '<', $naam or die "Kan $naam niet openen: $!\n";
    local $/;    # hele bestand in één keer inlezen
    my $tekst = <$fh>;
    close $fh;
    return $tekst;
}

sub parse {
    my ($tekst) = @_;
    my ($regel) = split /\r?\n/, $tekst;
    my @blokken = $regel =~ /\[([^\]]*)\]/g;

    my @ops;
    
    for my $blok (@blokken) {
        if ($blok =~ /^\*(\d+)$/) {
            my $x = $1;
            push @ops, sub { $OPERATIES{times}->($_[0], $x) };
        }
        elsif ($blok =~ /^\/(\d+)$/) {
            my $x = $1;
            push @ops, sub { $OPERATIES{divide}->($_[0], $x) };
        }
        elsif ($blok =~ /^bksp$/) {
            push @ops, $OPERATIES{backspace};
        }
        elsif ($blok =~ /^oct$/) {
            push @ops, $OPERATIES{octal};   
        }
        elsif ($blok =~ /^(\d+)->(\d+)$/) {
            my $x = $1;
            my $y = $2;
            push @ops, sub { $OPERATIES{substitute}->($_[0], $x, $y) };
        }        
        elsif ($blok =~ /^(\d+)$/) {
            my $x = $1;
            push @ops, sub { $OPERATIES{append}->($_[0], $x) };
        }
        else {
            die "Onbekend blok: [$blok]\n";
        }

    }

    return \@ops;

}



sub deel1 {

    my ($data) = @_;
    my $total = 0;


    my %gezien;

    $gezien{0} = 1;

    my @ronde = (1..3);
    for(@ronde){
        my @vorige = keys %gezien;
        foreach my $op (@$data) {
            for my $key (@vorige) {
                my $value = $op->($key);
                $gezien{$value} = 1;
            }
        } 
    }

    for my $key (keys %gezien) { 
        $total += $key;
     }  

    return $total;

}

sub deel2 {

    my ($data) = @_;
    my $total = 0;
    my %gezien;

    $gezien{0} = 1;

    while(1) {
        my @vorige = keys %gezien;
        foreach my $op (@$data) {
            for my $key (@vorige) {
                my $value = $op->($key);
                if ($value < 10000){
                    $gezien{$value} = 1;
                }
            }
        } 
        my @newvorige = keys %gezien;
        if (scalar keys %gezien == scalar @vorige) {
            # nothing new added
            last;
        }
    }

    for my $key (keys %gezien) { 
        $total += $key;
     }  

    return $total;

}

my @VOORBEELDEN = (
    [ 'test.txt', 4268, 35332647 ],
);

sub test {
    for my $vb (@VOORBEELDEN) {
        my ($naam, $verwacht1, $verwacht2) = @$vb;
        my $data = parse(lees_bestand($naam));
        for my $paar ([ 'deel1', \&deel1, $verwacht1 ], [ 'deel2', \&deel2, $verwacht2 ]) {
            my ($deelnaam, $deel, $verwacht) = @$paar;
            next unless defined $verwacht;
            my $uitkomst = $deel->($data);
            my $status = $uitkomst == $verwacht ? 'OK' : 'FOUT';
            say "$status $naam $deelnaam: $uitkomst (verwacht $verwacht)";
        }
    }
}

sub main {
    test();
    my $naam = $ARGV[0] // 'input.txt';
    my $data = parse(lees_bestand($naam));
    say 'deel 1: ', deel1($data);
    say 'deel 2: ', deel2($data);
}

main();
