"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonDescriptionUpdated
    target = PersonTarget()
