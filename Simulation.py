import random
averageCost=0;
existingTokens=0;
existingRestyles=0;
SSSOnePackCost=600;
SSSFivePackCost=3000;
SSRestyleOneCost=300;
SSRestyleSixCost=1500;
SSRestyleThirteenCost=3000;
NPCPoints=0;
simulations=1000
costs={};
costSoFar=0;
for a in range(simulations):
    NPCPoints=0;
    costSoFar=0;
    existingTokens=0;
    existingRestyles=0;
    while existingRestyles<15:
        if(existingRestyles+13<=15):
            costSoFar+=SSRestyleThirteenCost;
            existingRestyles+=13;
        elif(existingRestyles+6<=15):
            costSoFar+=SSRestyleSixCost;
            existingRestyles+=6;
        elif(existingRestyles+1<=15):
            costSoFar+=SSRestyleOneCost;
            existingRestyles+=1;
            

    #print("Obtained required Recycling Tickets, price so far is :", costSoFar);


    while NPCPoints<15: #keep rerolling till you have enough points
        NPCPoints+=1; #add points
        #if(random.randint(1,100)==50):#1/100 chance to get it via gatcha
            #print("You got lucky, and got a random NPC!");
            #if(random.randint(1,10)==5):
                #print("Wow bonus! it was even the specific one you wanted!");
        if(random.randint(1,100)==50):#1/100 chance to get a bonus token
            #print("You got lucky, and got a DSSS!");
            existingTokens+=1;
        if(existingTokens<3):#if we need more, get some more.
            costSoFar+=SSSFivePackCost;
            existingTokens+=5;
            #print("bought new ones. spent so far", costSoFar);
        existingTokens-=3;#burn them
        luckyDip=random.randint(1,100);
        if(luckyDip<=20):
            existingTokens+=1; # you pulled one Style.
            #print("Burnt tokens, got 1 back. ", existingTokens, " left")
            if(random.randint(1,10)==5):#10%
                #print("You got lucky, and got a SSS/SPB!");
                existingTokens+=1;
        elif(luckyDip>20 and luckyDip<=60):
            existingTokens+=2; # you pulled Two Styles.
            #print("Burnt tokens, got 2 back. ", existingTokens, " left")
            if(random.randint(1,5)==2):#20%
                #print("You got lucky, and got a SPB!");
                existingTokens+=1;
        elif(luckyDip>60):
            existingTokens+=3; # you pulled Three Styles.
            #print("Burnt tokens, got 3 back. ", existingTokens, " left")
    averageCost+=costSoFar;
    #print("It cost you", costSoFar);
    print(costSoFar)
    if costSoFar in costs:
        costs[costSoFar]=costs[costSoFar]+1;
    else:
        costs[costSoFar]=1;
averageCost/=simulations;
print(costs)
#print("In average It cost you", averageCost);
