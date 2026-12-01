// Magma V2.30-1. Outer group equal to X-1 or X+1 on n = 2*X^2.
Q := [8,-8,-4,4,1];
P<x> := PolynomialRing(Integers());
assert Discriminant(&+[Q[i]*x^(5-i) : i in [1..5]]) ne 0;
points := IntegralQuarticPoints(Q);
signedPoints := {<p[1], Abs(p[2])> : p in points};
assert signedPoints eq {<-2,13>,<-1,3>,<0,1>,<1,1>};
print signedPoints;
