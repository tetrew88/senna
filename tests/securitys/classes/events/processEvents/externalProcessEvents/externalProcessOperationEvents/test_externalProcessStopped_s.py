"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStopped
    target = ExternalProcessTarget()
