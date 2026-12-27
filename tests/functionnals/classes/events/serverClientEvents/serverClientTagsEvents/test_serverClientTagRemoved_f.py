"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTagRemoved
    target = ServerClientTarget()
