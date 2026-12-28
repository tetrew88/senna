"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessCrashed
    target = ExternalProcessTarget()
