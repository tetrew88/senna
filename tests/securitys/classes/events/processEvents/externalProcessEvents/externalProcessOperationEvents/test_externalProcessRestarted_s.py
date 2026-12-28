"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessRestarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessRestarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessRestarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessRestarted
    target = ExternalProcessTarget()
