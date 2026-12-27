"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTagRemoved
    target = ServerClientTarget()
