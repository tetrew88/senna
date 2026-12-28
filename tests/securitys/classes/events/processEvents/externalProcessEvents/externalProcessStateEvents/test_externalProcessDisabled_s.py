"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessDisabled
    target = ExternalProcessTarget()
