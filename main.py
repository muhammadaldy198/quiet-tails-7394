import bisect, glob
self, = glob.glob('/input/*')
out = open(self.replace('in', 'out'), 'w')
for line in list(open(self))[2::2]:
    rows = []
    for value in map(int, line.split()):
        start = bisect.bisect(rows, value - 1)
        rows[start:start + 1] = value,
    print(len(rows), file=out)