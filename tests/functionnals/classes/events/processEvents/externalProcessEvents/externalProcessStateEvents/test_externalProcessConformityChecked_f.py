"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessConformityChecked
    target = ExternalProcessTarget()
