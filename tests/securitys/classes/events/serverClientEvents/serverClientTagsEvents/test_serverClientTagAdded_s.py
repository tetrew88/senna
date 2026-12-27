"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTagAdded
    target = ServerClientTarget()
