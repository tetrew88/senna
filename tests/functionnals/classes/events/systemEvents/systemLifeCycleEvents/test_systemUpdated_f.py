"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemUpdated
    target = SystemTarget()
