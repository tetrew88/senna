"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonExtraDataUpdated
    target = PersonTarget()
