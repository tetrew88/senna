"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemUpdated
    target = SystemTarget()
