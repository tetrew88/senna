"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileDescriptionUpdated
    target = DomicileTarget()