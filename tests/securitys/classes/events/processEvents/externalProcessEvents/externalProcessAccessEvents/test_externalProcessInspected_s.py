"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessInspected
    target = ExternalProcessTarget()
