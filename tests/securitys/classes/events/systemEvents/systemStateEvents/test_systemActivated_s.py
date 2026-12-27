"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemActivated
    target = SystemTarget()
