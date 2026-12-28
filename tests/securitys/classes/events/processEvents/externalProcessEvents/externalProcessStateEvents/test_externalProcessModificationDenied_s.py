"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessModificationDenied
    target = ExternalProcessTarget()
