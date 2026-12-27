"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTagAdded
    target = ServerClientTarget()
