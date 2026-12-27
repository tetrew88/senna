"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientConformityChecked
    target = ServerClientTarget()
