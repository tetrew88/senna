"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessModificationDenied
    target = ProcessTarget()
