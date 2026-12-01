// Magma V2.30-1. The four outer-group quartics with m <= 3 on n = 2*X^2.
cases := [
    <1,1,{<-2,13>,<-1,3>,<0,1>,<1,1>}>,
    <3,1,{<-1,9>,<1,3>,<2,3>}>,
    <3,3,{<-2,39>,<-1,9>,<0,3>,<1,3>}>,
    <3,5,{<-4,183>,<-2,45>,<-1,9>,<1,3>}>
];

P<x> := PolynomialRing(Integers());
for C in cases do
    m,t,expected := Explode(C);
    Q := [8*m*t,-8*m^2,4*m*(2*m-3*t),4*m^2,m*(4*t-3*m)];
    assert Discriminant(&+[Q[i]*x^(5-i) : i in [1..5]]) ne 0;
    points := IntegralQuarticPoints(Q,[1,m]);
    signedPoints := {<p[1], Abs(p[2])> : p in points};
    assert signedPoints eq expected;
    print m,t,signedPoints;
end for;
