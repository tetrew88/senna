"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDescriptionUpdated
    target = DomicileTarget()