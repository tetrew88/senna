"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientSaved
    target = ServerClientTarget()
