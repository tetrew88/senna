"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentModificationDenied
    target = SystemComponentTarget()
