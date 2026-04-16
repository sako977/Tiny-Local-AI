import fasttext
model = fasttext.train_unsupervised('train.txt', model='skipgram', dim=50, epoch=30)
model.save_model('local_model.bin')
print('Model trained')
