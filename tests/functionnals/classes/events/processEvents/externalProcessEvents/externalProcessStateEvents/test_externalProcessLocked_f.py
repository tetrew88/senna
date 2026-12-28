"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessLocked
    target = ExternalProcessTarget()
