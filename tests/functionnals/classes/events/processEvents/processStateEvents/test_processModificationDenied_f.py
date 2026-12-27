"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessModificationDenied
    target = ProcessTarget()
