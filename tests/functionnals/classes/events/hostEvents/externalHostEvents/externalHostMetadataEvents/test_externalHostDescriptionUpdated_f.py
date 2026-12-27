"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostDescriptionUpdated
    target = ExternalHostTarget()
