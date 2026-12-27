"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemDescriptionUpdated
    target = SystemTarget()
