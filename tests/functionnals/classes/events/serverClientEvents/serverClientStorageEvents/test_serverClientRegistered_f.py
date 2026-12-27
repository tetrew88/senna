"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientRegistered
    target = ServerClientTarget()
