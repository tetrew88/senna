"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentModificationDenied
    target = SystemComponentTarget()
