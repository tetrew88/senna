"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientUnregistered
    target = ServerClientTarget()
