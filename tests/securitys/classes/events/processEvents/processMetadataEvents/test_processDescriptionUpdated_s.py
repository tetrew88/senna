"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessDescriptionUpdated
    target = ProcessTarget()
