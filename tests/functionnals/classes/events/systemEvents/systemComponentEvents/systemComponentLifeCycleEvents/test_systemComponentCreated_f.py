"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentCreated
    target = SystemComponentTarget()
