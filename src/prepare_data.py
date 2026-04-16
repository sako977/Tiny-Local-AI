        import os
        with open('train.txt','w',encoding='utf-8') as out:
            for fn in os.listdir('files'):
                for line in open(os.path.join('files',fn),encoding='utf-8'):
                    if line.strip(): out.write(line.strip()+'
')
        print('Training data prepared')
