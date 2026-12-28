"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessExpired
    target = SennaProcessTarget()
