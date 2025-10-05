def top_n(items, n):
    """Return the top n items in an array in descending order.
    args:
        items (array): list  or array_like object
        n (int): num of items to return
    return:
          array: top n items, in desc order
    egs:
       >>>top _n([8,3,2,7,4],2)
         [8,7,3]
    """
    for i in range(n): #keep swapping until the top n items are in the front
        for j in range(len(items)-1-i):
            if items[j]<items[j+1]:
                items[j],items[j+1]=items[j+1],items[j]
    #get the last two items
    top_n = items[-n:]
    
    #return in descending order
    return top_n[::-1]
# Example usage