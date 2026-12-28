"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessCloned
    target = SennaProcessTarget()
