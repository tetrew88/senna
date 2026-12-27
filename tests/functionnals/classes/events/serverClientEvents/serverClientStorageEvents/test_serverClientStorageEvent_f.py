"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientStorageEvent
    target = ServerClientTarget()
