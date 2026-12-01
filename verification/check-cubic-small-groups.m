// Magma V2.30-1. Compare complete integral-point lists by two entry points.
// Each tuple contains (a,b,c,e,d) for a*y^2 = b*d^2*x^4 + c*d*x^2 + e.
cases := [
    <7,4,-12,15,1,{<1,1>,<4,11>}>,
    <7,4,-12,15,2,{<1,1>,<2,5>}>,
    <7,5,6,-4,1,{<1,1>,<4,14>}>,
    <7,5,6,-4,2,{<1,2>}>,
    <15,13,6,-4,1,{<1,1>}>,
    <15,13,6,-4,2,{<1,2>,<4,30>}>
];

for C in cases do
    a,b,c,e,d,expected := Explode(C);
    Q := [a,b*d^2,c*d,e];
    L := SIntegralLjunggrenPoints(Q, []);
    assert {<Abs(P[1]), Abs(P[2])> : P in L} eq expected;

    seed := a * (c eq -12 select 1 else d);
    R := IntegralQuarticPoints([a*b*d^2,0,a*c*d,0,a*e], [1,seed]);
    assert {<Abs(P[1]), Abs(P[2]) / a> : P in R} eq expected;

    print Q, expected;
end for;

print "All six point lists agree.";
