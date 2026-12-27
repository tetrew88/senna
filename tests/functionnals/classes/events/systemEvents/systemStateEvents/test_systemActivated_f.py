"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemActivated
    target = SystemTarget()
