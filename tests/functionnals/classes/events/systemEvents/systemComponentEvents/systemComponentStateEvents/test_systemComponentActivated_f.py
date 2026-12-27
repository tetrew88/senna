"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentActivated
    target = SystemComponentTarget()
