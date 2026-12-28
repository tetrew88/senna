"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessUnlocked
    target = ExternalProcessTarget()
