"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessConformityChecked
    target = ExternalProcessTarget()
