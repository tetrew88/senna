"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessSuspended import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSuspended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSuspended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSuspended
    target = ExternalProcessTarget()
