"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSaved
    target = ExternalProcessTarget()
