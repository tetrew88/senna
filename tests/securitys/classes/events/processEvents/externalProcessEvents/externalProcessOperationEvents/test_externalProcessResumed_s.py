"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessResumed import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessResumed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessResumed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessResumed
    target = ExternalProcessTarget()
