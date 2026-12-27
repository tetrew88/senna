"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientActivated
    target = ServerClientTarget()
