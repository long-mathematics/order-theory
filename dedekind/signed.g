# Run with gap -q -b signed.g. Each output line is a GAP list, also valid JSON.
SizeScreen([4096, 100]);;
Enumerate := function(n,p,k)
    local G, levels, i, H, K, subs, j, weights, w, out, gens, x;
    G := Group(Concatenation(GeneratorsOfGroup(SylowSubgroup(SymmetricGroup(n),p)),[(n+1,n+2)]));
    levels := [[G]];
    for i in [2..k] do
        # All maximal subgroups of a finite p-group are normal.
        Add(levels,Set(Concatenation(List(levels[i-1],MaximalSubgroupClassReps))));
    od;
    subs := Concatenation(Reversed(levels));
    weights := [];
    out := OutputTextFile(Concatenation("signed-",String(n),"-",String(p),"-",String(k),".jsonl"),false);
    SetPrintFormattingStatus(out,false);
    for i in [1..Length(subs)] do
        H := subs[i];
        w := 1;
        for j in [1..i-1] do
            if Size(subs[j]) < Size(H) and IsSubgroup(H,subs[j]) then w := w-weights[j]; fi;
        od;
        Add(weights,w);
        gens := List(GeneratorsOfGroup(H),x->List([1..n+2],j->(j^x)-1));
        PrintTo(out,[Index(G,H),w,gens],"\n");
    od;
    CloseStream(out);
    Print([n,p,k]," subgroup counts by index ",List(levels,Length),"\n");
end;;
for params in [[8,2,4],[9,2,4],[10,2,4],[11,2,3],[12,2,2]] do
    CallFuncList(Enumerate,params);
od;
QUIT;
