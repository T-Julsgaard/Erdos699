// Magma V2.30-1. Fixed cubics from the two-adic boundary.
Z<x> := PolynomialRing(Integers());
retained := {};
for branch in [<1,4>,<1,5>,<1,6>,<3,2>] do
    lam,delta := Explode(branch);
    c := 2^delta;
    checked := 0;
    for r0 in [1..(lam^3*c div 4)-1 by 2] do
        for w in [1..(lam^3*c div 4)-1 by 2] do
            if 4*r0*w ge lam^3*c or GCD(lam,r0*w) ne 1 then
                continue;
            end if;
            f := w*x^3-(c div 2)*(lam^2*x^2-lam*r0*x+r0^2);
            rhs := -r0^2;
            content := Content(f);
            if rhs mod content ne 0 then
                continue;
            end if;
            f := Z ! (f/content);
            rhs := rhs div content;
            if not IsIrreducible(ChangeRing(f,Rationals())) then
                assert branch eq <1,4>;
                // In each case B > 2*r0*G makes both factors positive.
                assert (r0 eq 1 and w eq 3 and f eq (x-2)*(3*x^2-2*x+4)) or
                       (r0 eq 3 and w eq 1 and f eq (x-6)*(x^2-2*x+12));
                assert rhs lt 0;
                continue;
            end if;
            for point in Solutions(ThueSystem(f),rhs) do
                B,G := Explode(point);
                if B le 0 or G le 0 or IsEven(B) then
                    continue;
                end if;
                power := Valuation(G,2);
                if IsOdd(power) or G ne 2^power then
                    continue;
                end if;
                n := c*G^3;
                if 2*G*r0 ge lam*B or 2*w*G^2*B ge lam^2*n then
                    continue;
                end if;
                if (n-2) mod (2*B) ne 0 or (n-1) mod lam ne 0 then
                    continue;
                end if;
                Include(~retained,<lam,delta,r0,w,B,G,n>);
            end for;
            checked +:= 1;
        end for;
    end for;
    print branch,checked;
end for;

assert retained eq {<1,4,1,1,7,1,16>,<1,5,1,1,15,1,32>,
                    <1,6,1,1,31,1,64>,<3,2,1,13,1,1,4>};
print retained;

for delta in [2..5] do
    c := 2^delta;
    cap := (9*c*256^3) div (16*255^3);
    checked := 0;
    for r1 in [1..cap by 2] do
        for w1 in [1..cap by 2] do
            if r1*w1^2 gt cap then
                continue;
            end if;
            f := r1*x^3 + (c div 2)*(x-w1);
            rhs := -w1;
            content := Content(f);
            if rhs mod content ne 0 then
                continue;
            end if;
            f := Z ! (f/content);
            rhs := rhs div content;
            if not IsIrreducible(ChangeRing(f,Rationals())) then
                assert delta eq 4;
                // With B,T positive, the quadratic factors exceed the right sides in magnitude.
                assert (r1 eq 1 and w1 eq 3 and rhs eq -3 and f eq (x-2)*(x^2+2*x+12)) or
                       (r1 eq 9 and w1 eq 1 and rhs eq -1 and f eq (3*x-2)*(3*x^2+2*x+4));
                continue;
            end if;
            for point in Solutions(ThueSystem(f),rhs) do
                B,T := Explode(point);
                if B le 0 or T le 0 or IsEven(B) then
                    continue;
                end if;
                if T ne 2^Valuation(T,2) then
                    continue;
                end if;
                n := c*T^3;
                if (n-2) mod (2*B) ne 0 then
                    continue;
                end if;
                assert 4*T*(n-1)*B^2*r1 gt (n-2)^2;
            end for;
            checked +:= 1;
        end for;
    end for;
    print "Shifted",delta,checked;
end for;
