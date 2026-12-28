"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessInitialized
    target = SennaProcessTarget()
