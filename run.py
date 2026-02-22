import torch
import torch.nn as nn
import torch.nn.functional as f
import torch.optim as optim
import numpy as np
from torch.autograd import variable as v
import sys
sys.path.append('./')
from main import Main
from buffer.buffer import Buffer
if __name__ =="__main__":
  buffer = Buffer()
  main = Main(21,5,5,buffer,2,100,100)
  main.run()

#this help to run from saving data into buffer