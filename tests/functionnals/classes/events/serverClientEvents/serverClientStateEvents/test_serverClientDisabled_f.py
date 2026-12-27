"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientDisabled
    target = ServerClientTarget()
