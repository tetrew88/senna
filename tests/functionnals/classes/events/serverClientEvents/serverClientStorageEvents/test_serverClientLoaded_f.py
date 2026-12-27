"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientLoaded
    target = ServerClientTarget()
