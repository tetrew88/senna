"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessActivated
    target = ExternalProcessTarget()
