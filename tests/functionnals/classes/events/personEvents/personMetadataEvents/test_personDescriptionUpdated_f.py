"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonDescriptionUpdated
    target = PersonTarget()
