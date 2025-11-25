import time
import asyncio

async def brew_coffee(t:int)->str:
    print(f'Brewing coffee for customer {t}!')
    await asyncio.sleep(t)
    return f'Your coffee is Ready in {t} mins'

async def toast_bagle(t:int)->str:
    print(f'Toasting bagle for customer {t}')
    await asyncio.sleep(t)
    return f'Your toast is Ready in {t} mins'

def play_song(t:int)->str:
    print(f'Starting tape recorder for user {t}!')
    time.sleep(t)
    return f'Playing your favourite song in {t} mins!'

async def main():
    start_time=time.time()
    #Create Task Manually
    coffee=asyncio.create_task(brew_coffee(6))
    bagle=asyncio.create_task(toast_bagle(3))
    play_my_song=asyncio.create_task(asyncio.to_thread(play_song,4))

    my_bagle=await bagle
    print(my_bagle)

    my_coffe=await coffee
    print(my_coffe)

    song=await play_my_song
    print(song)

    #Gather Coroutines
    coroutines=[brew_coffee(i) for i in range(3,6)]
    results=asyncio.gather(*coroutines,return_exceptions=True)
    res=await results
    print(res)

    #Gather tasks
    tasks=[asyncio.create_task(toast_bagle(i)) for i in range(3,6)]
    results=await asyncio.gather(*tasks,return_exceptions=True)
    print(results)
    
    #Task Group
    async with asyncio.TaskGroup() as tg:
        results=[tg.create_task(asyncio.to_thread(play_song,i)) for i in range(3,6)]
    print([result.result() for result in results ])
    



    end_time=time.time()
    print(f'Total time taken {end_time-start_time:.2f}')

asyncio.run(main())




