"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientUpdated
    target = ServerClientTarget()
