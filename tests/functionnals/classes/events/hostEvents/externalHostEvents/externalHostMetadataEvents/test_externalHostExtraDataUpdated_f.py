"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostExtraDataUpdated
    target = ExternalHostTarget()
