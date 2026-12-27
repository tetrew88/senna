"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientInspected
    target = ServerClientTarget()
