"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemCreated
    target = SystemTarget()
