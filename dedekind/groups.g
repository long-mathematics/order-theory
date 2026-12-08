# Run with gap -q -b groups.g. Each output line is a GAP list, also valid JSON.
SizeScreen([4096, 100]);;
Enumerate := function(n,p,k)
    local G, levels, i, H, K, subs, j, weights, w, out, gens, x;
    G := SylowSubgroup(SymmetricGroup(n),p);
    levels := [[G]];
    for i in [2..k] do
        # All maximal subgroups of a finite p-group are normal.
        Add(levels,Set(Concatenation(List(levels[i-1],MaximalSubgroupClassReps))));
    od;
    subs := Concatenation(Reversed(levels));
    weights := [];
    out := OutputTextFile(Concatenation("groups-",String(n),"-",String(p),"-",String(k),".jsonl"),false);
    SetPrintFormattingStatus(out,false);
    for i in [1..Length(subs)] do
        H := subs[i];
        w := 1;
        for j in [1..i-1] do
            if Size(subs[j]) < Size(H) and IsSubgroup(H,subs[j]) then w := w-weights[j]; fi;
        od;
        Add(weights,w);
        gens := List(GeneratorsOfGroup(H),x->List([1..n],j->(j^x)-1));
        PrintTo(out,[Index(G,H),w,gens],"\n");
    od;
    CloseStream(out);
    Print([n,p,k]," subgroup counts by index ",List(levels,Length),"\n");
end;;
for params in [[8,2,3],[9,2,3],[9,3,2],[10,2,3],[10,3,2],[10,3,3],[11,3,2],[12,3,2],[13,3,1],[15,3,1]] do
    CallFuncList(Enumerate,params);
od;
QUIT;
