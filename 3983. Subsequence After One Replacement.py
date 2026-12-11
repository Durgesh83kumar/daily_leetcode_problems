class Solution(object):
    def canMakeSubsequence(self, s, t):
        p = len(s)
        q = len(t)
        pr = [0]*(p+1)
        j=0
        okay=True
        for i in range(p):
            if okay:
                while(j<q and t[j]!=s[i]):
                    j+=1
                if(j<q):
                    j+=1
                    pr[i+1]=j
                else:
                    okay = False
            if not okay:
                pr[i+1]=float('inf')
        su=[0]*(p+1)
        j = q-1
        okay = True
        for i in range(p-1,-1,-1):
            if okay:
                while j>=0 and t[j]!=s[i]:
                    j-=1
                if j>=0:
                    su[i]=q-j
                    j-=1
                else:
                    okay=False
            if not okay:
                su[i]=float('inf')
        if pr[p]<=q:
            return True
        for i in range(p):
            left = pr[i]
            right = su[i+1]
            if left+1+right<=q:
                return True
        return False
        