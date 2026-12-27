"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemCreated
    target = SystemTarget()
