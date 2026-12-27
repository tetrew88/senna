"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentUpdated
    target = SystemComponentTarget()
