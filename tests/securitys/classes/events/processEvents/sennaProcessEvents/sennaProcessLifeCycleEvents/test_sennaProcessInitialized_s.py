"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessInitialized
    target = SennaProcessTarget()
